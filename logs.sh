#!/bin/bash

# ============================================
# 📜 Script para ver logs del backend (Pana Gaming)
# ============================================
# Opciones:
#   --no-follow     Muestra los logs y sale (por defecto sigue en vivo: -f)
#   --tail N        Número de últimas líneas (por defecto: 100)
#   --timestamps    Muestra marcas de tiempo
# ============================================

# === CONFIGURACIÓN ===
SERVICE_NAME="backend"
CONTAINER_FALLBACK_NAME="panagaming-backend"
NETWORK_NAME="mc-block-net"
DOCKER_COMPOSE_FILE="docker-compose.yml"

# === COLORES PARA LA TERMINAL ===
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
RED="\033[0;31m"
BLUE="\033[0;34m"
NC="\033[0m"

log()  { echo -e "${BLUE}[INFO]${NC} $1"; }
warn() { echo -e "${YELLOW}[ADVERTENCIA]${NC} $1"; }
error(){ echo -e "${RED}[ERROR]${NC} $1"; exit 1; }
ok()   { echo -e "${GREEN}[OK]${NC} $1"; }

# === VERIFICAR DEPENDENCIAS ===
command -v docker >/dev/null 2>&1 || error "Docker no está instalado o no está en PATH."

# Detectar comando compose disponible
COMPOSE_CMD=""
if docker compose version >/dev/null 2>&1; then
  COMPOSE_CMD="sudo docker compose"
elif command -v docker-compose >/dev/null 2>&1; then
  COMPOSE_CMD="sudo docker-compose"
fi

# === PARSEAR OPCIONES ===
FOLLOW="-f"
TAIL="100"
TIMESTAMPS=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --no-follow)
      FOLLOW=""
      shift
      ;;
    --tail)
      TAIL="${2:-100}"
      shift 2
      ;;
    --timestamps|-t)
      TIMESTAMPS="--timestamps"
      shift
      ;;
    *)
      warn "Opción desconocida ignorada: $1"
      shift
      ;;
  esac
done

# === MOSTRAR LOGS ===
if [ -f "$DOCKER_COMPOSE_FILE" ] && [ -n "$COMPOSE_CMD" ] && $COMPOSE_CMD -f "$DOCKER_COMPOSE_FILE" ps -q "$SERVICE_NAME" >/dev/null 2>&1; then
  TARGET_ID=$($COMPOSE_CMD -f "$DOCKER_COMPOSE_FILE" ps -q "$SERVICE_NAME")
  if [ -n "$TARGET_ID" ]; then
    log "Mostrando logs del servicio '$SERVICE_NAME' (compose)..."
    # shellcheck disable=SC2086
    $COMPOSE_CMD -f "$DOCKER_COMPOSE_FILE" logs $FOLLOW --tail "$TAIL" $TIMESTAMPS "$SERVICE_NAME"
    exit 0
  fi
fi

# Fallback 1: contenedor independiente (por ejemplo, ejecutado con docker run)
if sudo docker ps -a --format '{{.Names}}' | grep -qx "$CONTAINER_FALLBACK_NAME"; then
  log "Mostrando logs del contenedor '$CONTAINER_FALLBACK_NAME'..."
  # shellcheck disable=SC2086
  sudo docker logs $FOLLOW --tail "$TAIL" $TIMESTAMPS "$CONTAINER_FALLBACK_NAME"
  exit 0
fi

# Fallback 2: buscar contenedor relacionado con backend/api en la red mc-block-net
if sudo docker network inspect "$NETWORK_NAME" >/dev/null 2>&1; then
  DETECTED_CONTAINER=$(sudo docker network inspect "$NETWORK_NAME" \
    --format '{{range .Containers}}{{.Name}} {{end}}' | tr ' ' '\n' | grep -iE 'backend|api|launcher' | head -n 1)
  if [ -n "$DETECTED_CONTAINER" ]; then
    warn "Usando contenedor detectado en $NETWORK_NAME: $DETECTED_CONTAINER"
    # shellcheck disable=SC2086
    sudo docker logs $FOLLOW --tail "$TAIL" $TIMESTAMPS "$DETECTED_CONTAINER"
    exit 0
  fi
fi

error "No se encontró ningún contenedor activo para el servicio '$SERVICE_NAME' ni '$CONTAINER_FALLBACK_NAME'."