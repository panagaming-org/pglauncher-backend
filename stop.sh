#!/bin/bash

# ============================================
# 🛑 Script para detener Pana Gaming
# ============================================
# Detiene y elimina los contenedores del compose.
# Opciones:
#   --volumes          Elimina también los volúmenes (¡borra datos de DB!)
#   --remove-network   Elimina la red Docker si no tiene contenedores conectados
# ============================================

# === CONFIGURACIÓN ===
NETWORK_NAME="mc-block-net"
DOCKER_COMPOSE_FILE="docker-compose.yml"

# === COLORES PARA LA TERMINAL ===
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
RED="\033[0;31m"
BLUE="\033[0;34m"
NC="\033[0m" # Sin color

# === FUNCIONES AUXILIARES ===
log() {
  echo -e "${BLUE}[INFO]${NC} $1"
}

warn() {
  echo -e "${YELLOW}[ADVERTENCIA]${NC} $1"
}

error() {
  echo -e "${RED}[ERROR]${NC} $1"
  exit 1
}

ok() {
  echo -e "${GREEN}[OK]${NC} $1"
}

# === VERIFICAR DEPENDENCIAS ===
command -v docker >/dev/null 2>&1 || error "Docker no está instalado o no está en PATH."

# Detectar comando compose disponible
if docker compose version >/dev/null 2>&1; then
  COMPOSE_CMD="sudo docker compose"
elif command -v docker-compose >/dev/null 2>&1; then
  COMPOSE_CMD="sudo docker-compose"
else
  error "docker-compose no está disponible."
fi

# === PARSEAR OPCIONES ===
DOWN_ARGS=()
REMOVE_NETWORK=false

for arg in "$@"; do
  case "$arg" in
    --volumes|-v)
      DOWN_ARGS+=("-v")
      ;;
    --remove-network)
      REMOVE_NETWORK=true
      ;;
    *)
      warn "Opción desconocida ignorada: $arg"
      ;;
  esac
done

# === DETENER CONTENEDORES ===
if [ -f "$DOCKER_COMPOSE_FILE" ]; then
  if [ ${#DOWN_ARGS[@]} -gt 0 ]; then
    warn "Deteniendo contenedores y eliminando volúmenes..."
  else
    log "Deteniendo contenedores desde $DOCKER_COMPOSE_FILE..."
  fi
  $COMPOSE_CMD -f "$DOCKER_COMPOSE_FILE" down "${DOWN_ARGS[@]}" || error "Error al detener los contenedores."
  ok "Contenedores detenidos correctamente."
else
  warn "No se encontró $DOCKER_COMPOSE_FILE. Buscando contenedores en la red $NETWORK_NAME..."
  if docker network inspect "$NETWORK_NAME" >/dev/null 2>&1; then
    CONTAINERS=$(sudo docker network inspect "$NETWORK_NAME" --format '{{range .Containers}}{{.Name}} {{end}}')
    if [ -n "$CONTAINERS" ]; then
      sudo docker stop $CONTAINERS || error "Error al detener contenedores."
      sudo docker rm $CONTAINERS || error "Error al eliminar contenedores."
      ok "Contenedores detenidos: $CONTAINERS"
    else
      log "No hay contenedores activos en la red $NETWORK_NAME."
    fi
  else
    warn "La red $NETWORK_NAME tampoco existe."
  fi
fi

# === ELIMINAR RED OPCIONAL ===
if [ "$REMOVE_NETWORK" = true ]; then
  if docker network inspect "$NETWORK_NAME" >/dev/null 2>&1; then
    log "Eliminando red $NETWORK_NAME..."
    if sudo docker network rm "$NETWORK_NAME" >/dev/null 2>&1; then
      ok "Red $NETWORK_NAME eliminada."
    else
      warn "No se pudo eliminar $NETWORK_NAME (probablemente aún tenga contenedores conectados)."
    fi
  fi
fi

# === ESTADO FINAL ===
echo ""
log "Contenedores restantes en ejecución:"
sudo docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"