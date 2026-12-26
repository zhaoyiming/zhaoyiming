# Profile, academic site and blog

Make changes in [zhaoyiming/zhaoyiming](https://github.com/zhaoyiming/zhaoyiming). The root [README](README.md) is the public GitHub profile.

| Source | Preview or build | Published at |
| --- | --- | --- |
| [research-cv](research-cv/) | [Compile both PDFs and regenerate the site](research-cv/README.md) | [Academic homepage](https://zhaoyiming.github.io/research-cv/) |
| [blog](blog/) | [Build or preview Hexo](blog/README.md#preview-locally) | [Personal blog](https://zhaoyiming.github.io/) |

The CV and Hexo workflows check the two directories separately. The Material theme is an optional archived submodule. The active Fluid theme and all posts are in the repository.

## Publishing

Commit the source changes to this repository first. For a CV release, include the generated HTML, PDFs and any new assets. After the checks pass, use the matching command from the repository root on the updated main branch.

```sh
git subtree push --prefix=research-cv git@github.com:zhaoyiming/research-cv.git main
git subtree push --prefix=blog git@github.com:zhaoyiming/zhaoyiming.github.io.git hexo
```

The first command publishes the academic site. The second updates the blog source mirror only. The blog uses a separate master branch for the live site. For an intentional blog release, review the output of `npm run build` in `blog/` and publish using the Hexo deployment configuration in [blog/_config.yml](blog/_config.yml).

Keep changes in the source directories so both mirrors can fast-forward. If a push is rejected, check the remote branch for independent edits before integrating them. No cross-repository credentials are stored in Actions.
