# Install and Configure ZSH

## Step 1: Install ZSH packages
```bash
python install_zsh_packages.py
```

## Step 2: Make Zsh the default shell
```bash
chsh -s /bin/zsh
```

## Step 3: Install Oh-My-Zsh

```bash
# Requires curl 
# sudo pacman -S --needed curl
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

## Step 4: Install Powerlevel10k
```bash
# Requires git
# sudo pacman -S --needed git
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git "${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k"
```

## Step 5: Copy .zshrc to home dir
```bash
python copy_zshrc.py
```
