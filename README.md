# Momo · Blog source

**English** · [简体中文](README_zh.md)

Source for [Momo](https://zhaoyiming.github.io/), a personal blog built with Hexo. This branch contains the posts, theme sources and site configuration.

[Read the blog](https://zhaoyiming.github.io/)　·　[Posts](source/_posts/)　·　[Themes](themes/)　·　[Site settings](_config.yml)

## Preview locally

With Node.js and npm installed, run from the repository root.

```bash
npm ci
npx hexo server
```

Open `http://localhost:4000/`. To generate a static copy without publishing, run `npx hexo generate`. The project pins its dependencies in [package-lock.json](package-lock.json).
