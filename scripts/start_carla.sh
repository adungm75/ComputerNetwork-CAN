#!/usr/bin/env bash
# Start the CARLA server directly on Town02_Opt with a small texture pool (8 GB RAM / 4 GB VRAM).
# The packaged server ignores a map given on the command line and always loads Town10HD first,
# so the start map is set in a private config directory; the CARLA installation is not modified.
# 30 FPS cap: an idle server otherwise renders at ~300 FPS (the simulation needs 20 Hz).
# Usage: scripts/start_carla.sh [--window] [extra CarlaUE4 options]
set -euo pipefail

carla_root="${CARLA_ROOT:-$HOME/carla}"
user_dir="${XDG_CACHE_HOME:-$HOME/.cache}/canav-carla"
display=(-RenderOffScreen)
if [[ "${1:-}" == "--window" ]]; then
    display=(-windowed -ResX=960 -ResY=540)
    shift
fi

mkdir -p "$user_dir/Saved/Config/LinuxNoEditor"
cat > "$user_dir/Saved/Config/LinuxNoEditor/Engine.ini" <<'INI'
[/Script/EngineSettings.GameMapsSettings]
GameDefaultMap=/Game/Carla/Maps/Town02_Opt.Town02_Opt
ServerDefaultMap=/Game/Carla/Maps/Town02_Opt.Town02_Opt
TransitionMap=/Game/Carla/Maps/Town02_Opt.Town02_Opt

[/Script/Engine.RendererSettings]
r.Streaming.PoolSize=800

[/Script/Engine.Engine]
bSmoothFrameRate=true
SmoothedFrameRateRange=(LowerBound=(Type="ERangeBoundTypes::Inclusive",Value=5),UpperBound=(Type="ERangeBoundTypes::Exclusive",Value=30))
INI

exec "$carla_root/CarlaUE4.sh" "-userdir=$user_dir/" -quality-level=Low -prefernvidia -nosound \
    "${display[@]}" "$@"
