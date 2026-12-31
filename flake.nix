{
  description = "Moist operating headquarters and archived research checks";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  outputs = { self, nixpkgs }:
    let
      each = nixpkgs.lib.genAttrs [ "x86_64-linux" "aarch64-linux" "aarch64-darwin" ];
      tools = p: [ p.python3 p.gnumake p.git p.gnutar p.gzip p.patch p.diffutils p.coreutils ];
    in {
      devShells = each (system:
        let p = nixpkgs.legacyPackages.${system};
        in { default = p.mkShell { packages = tools p; }; });
      checks = each (system:
        let p = nixpkgs.legacyPackages.${system};
        in {
          operations = p.runCommand "fukt-operations-check" { nativeBuildInputs = tools p; } ''
            cp -R ${self} source
            chmod -R u+w source
            cd source
            make operations-check
            touch "$out"
          '';
          research = p.runCommand "fukt-m1" { nativeBuildInputs = tools p; } ''
            cp -R ${self} source
            chmod -R u+w source
            cd source
            make release-check
            cp -r build "$out"
          '';
        });
    };
}
