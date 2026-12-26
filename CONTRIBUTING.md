# Profile, academic site and blog

Make changes in [zhaoyiming/zhaoyiming](https://github.com/zhaoyiming/zhaoyiming). The root [README](README.md) is the public GitHub profile.

| Source | Preview or build | Published at |
| --- | --- | --- |
| [research-cv](research-cv/) | [Compile both PDFs and regenerate the site](research-cv/README.md) | [Academic homepage](https://zhaoyiming.github.io/research-cv/) |
| [blog](blog/) | [Build or preview Hexo](blog/README.md#preview-locally) | [Personal blog](https://zhaoyiming.github.io/) |

The CV and Hexo workflows check the two directories separately. The Material theme is an optional archived submodule. The active Fluid theme and all posts are in the repository.

## Publishing

Both sites are served from the [master branch](https://github.com/zhaoyiming/zhaoyiming.github.io/tree/master) of `zhaoyiming.github.io`. The blog lives at the root and the academic site lives under `research-cv/`. Hexo's standalone deployer is disabled because it can replace the entire branch.

Commit your source changes and check the build first. From the updated main branch, clone the live site into a fresh temporary directory.

```sh
pages=$(mktemp -d)
git clone --single-branch --branch master git@github.com:zhaoyiming/zhaoyiming.github.io.git "$pages"
```

For an academic update, copy the committed pages, assets and CVs.

```sh
git archive HEAD research-cv/index.html research-cv/zh.html research-cv/assets \
  research-cv/Yiming_Zhao_CV_EN.pdf research-cv/赵一鸣_CV_CN.pdf | tar -xf - -C "$pages"
```

For a blog update, build the posts and copy the output. The exclusion keeps the academic site intact.

```sh
(cd blog && npm ci --ignore-scripts && npm run build) &&
  rsync -a --exclude='/research-cv/' --exclude='/.git/' blog/public/ "$pages/"
```

Review the changes. Remove obsolete files individually if needed. Keep the root `.nojekyll` file and check that both homepages and both PDFs are present before pushing.

```sh
git -C "$pages" add -A
git -C "$pages" diff --cached --stat
git -C "$pages" commit -m "Update published site"
git -C "$pages" push origin master
```

To refresh the blog source mirror, run `git subtree push --prefix=blog git@github.com:zhaoyiming/zhaoyiming.github.io.git hexo`. This does not change the live site.
