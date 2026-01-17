{ pkgs, lib, config, inputs, ... }:

{
  # https://devenv.sh/basics/
  env.GREET = "devenv";
  env.PYTHONPATH = "./src";
  # env.SDL_VIDEO_WAYLAND_ALLOW_LIBDECOR = 0;
  # env.SDL_HINT_VIDEO_HIGHDPI_DISABLED = 1;
  env.SDL_VIDEODRIVER = "x11";
  env.LD_LIBRARY_PATH = "$LD_LIBRARY_PATH:${pkgs.glib}/lib";

  # https://devenv.sh/packages/

  # https://devenv.sh/languages/

  languages.python = {
    enable = true;
    # version = "3.11";
    venv.enable = true;
    uv.enable = true;
    uv.sync.enable = true;
  };

  packages = with pkgs; [
    git
    # cudaPackages.cudatoolkit
    zlib
    mesa
    libGL
    libdrm

    # SDL2 mixer for audio support
    glib
    SDL2_mixer

    # Wayland
    # wayland
    # libxkbcommon

    # Xwayland packages
    xorg.libX11
    xorg.libXcursor
    xorg.libXrandr
    xorg.libXinerama
    xorg.libXi
    xorg.libXext
    xorg.libXrender
    xwayland
  ];

  # https://devenv.sh/processes/
  # processes.dev.exec = "${lib.getExe pkgs.watchexec} -n -- ls -la";

  # https://devenv.sh/services/
  # services.postgres.enable = true;

  # https://devenv.sh/scripts/
  scripts.hello.exec = ''
    echo hello from $GREET
  '';

  # https://devenv.sh/basics/
  enterShell = ''
    hello         # Run scripts directly
    git --version # Use packages
  '';

  # https://devenv.sh/tasks/
  # tasks = {
  #   "myproj:setup".exec = "mytool build";
  #   "devenv:enterShell".after = [ "myproj:setup" ];
  # };

  # https://devenv.sh/tests/
  enterTest = ''
    echo "Running tests"
    git --version | grep --color=auto "${pkgs.git.version}"
  '';

  # https://devenv.sh/git-hooks/
  # git-hooks.hooks.shellcheck.enable = true;

  # See full reference at https://devenv.sh/reference/options/
}
