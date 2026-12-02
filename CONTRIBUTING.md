# Contributing to Frindo

Built something with Frindo? Share it, so other people can build it too. This page explains how.

You don't need to use the same parts as the main guides. Projects with a different motor
controller, a different computer, or no computer at all are just as welcome. What matters is that
other people can follow your project and end up with something that works.

- [Two ways to share a project](#two-ways-to-share-a-project)
- [What a project needs](#what-a-project-needs)
- [Licence: what you agree to](#licence-what-you-agree-to)
- [Photos](#photos)
- [Using the Frindo name](#using-the-frindo-name)
- [How to add your project](#how-to-add-your-project)
- [What happens next](#what-happens-next)
- [Fixing the guides](#fixing-the-guides)

---

## Two ways to share a project

| | Your project in this repository | A link to your project |
|---|---|---|
| **Where it lives** | In `projects/community/`, next to the official projects | Wherever you keep it already: your own GitHub repository, website, or Printables |
| **On frindo.org** | Its own page, built from your guide | A row in the projects list, linking to it |
| **Best for** | A complete project with a step-by-step guide | A project you already publish elsewhere, or one you want to keep control of |
| **Licence** | The same licences as the rest of Frindo (see below) | Your choice. We just link to it |

Either way, the project stays yours: your name is on it, and you look after it.

---

## What a project needs

- **You have built it**, on a Frindo, and it works.
- **Someone else could build it from what you've written.** List every part to print and buy, and
  give the steps in order. Assume the reader has finished the
  [chassis build guide](BUILD.md) and nothing more.
- **It is safe to follow.** Say so wherever a step involves the battery, soldering, sharp tools or
  anything that could get hot or move suddenly. Nothing that connects to mains electricity.
- **It is your own work**, or you credit anyone else's work you've used and their licence allows it.

The [project template](projects/community/_template/README.md) has a heading for each part of a
guide, so you can't miss anything out.

---

## Licence: what you agree to

Everything in this repository is open, so anyone can use, change and share it. Your project
joins it on the same terms. By sending a project to this repository, you agree that:

- your **guide, design files and photos** are published under
  [CC BY-SA 4.0](LICENSE), the same licence as the rest of Frindo
- your **code** (scripts, programs, launch files) is published under the
  [MIT licence](https://opensource.org/license/mit)
- you have the right to publish all of it under those licences

You keep the copyright in your own work. The licences give everyone else permission to use it, as
long as they credit you, and under CC BY-SA, share their changes on the same terms.

> [!IMPORTANT]
> Don't include anything you didn't make yourself unless its licence allows it, and say where it
> came from. Files marked "non-commercial" (NC) or "no derivatives" (ND) can't be included, because
> those licences don't fit with CC BY-SA. Link to them instead.

Linked projects keep whatever licence you choose.

---

## Photos

Good photos make a guide much easier to follow: one of the finished project, and one for any
step where the words alone could be misread.

- **Photos of robots, not people.** No children, and no adults who could be recognised, unless
  they have agreed to it.
- **Check what else is in the picture**: addresses, screens, other people's work.
- **Remove the location.** Most phones store where a photo was taken inside the file. Turn off
  location for the camera, or strip it before you upload.
- **JPEG, no more than 1600 pixels across and about 500 KB each.** Big photos make the repository
  slow for everyone to download.

---

## Using the Frindo name

The Frindo design is open, but the **Frindo name** is not part of the open licence: Frindo™ is a
trade mark of Jonathan Luke. That keeps "Frindo" meaning the robot people know they can build.

- ✅ You can say what your project is for: *"a line follower for Frindo"*, *"built on Frindo"*,
  *"a Frindo project"*.
- ❌ Don't call your project, or anything you sell, "Frindo" or a name that sounds official, such
  as *"Frindo Pro"* or *"Frindo Mini"*.

The licence lets you sell prints or kits of your project. If you do, give them their own name.

---

## How to add your project

This uses GitHub pull requests. If you haven't used GitHub before, its guide to
[contributing to a project](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project)
walks you through each step. If you'd rather not use GitHub at all, email
[hello@frindo.org](mailto:hello@frindo.org) and we'll help.

### Your project in this repository

1. **Fork** this repository on GitHub, so you have your own copy to change.
2. **Copy the template folder.** Copy `projects/community/_template` to
   `projects/community/your-project-name`. Use lower case and hyphens, for example
   `projects/community/line-follower`.
3. **Write your guide** in your folder's `README.md`, following the headings in the template. Put
   print files (STL, 3MF) and code in `files/`, and photos in `images/`.
4. **Add your project to the list.** In [`projects/README.md`](projects/README.md), add a row to
   the community projects table.
5. **Open a pull request.** The form asks you to confirm the licence and photo points above.

### A link to your project

Open an [issue](https://github.com/frindo-robot/frindo/issues/new) with the project's name, a
one-line description, the link, and your name as you'd like it shown. Or add the row to the "linked
projects" table in [`projects/README.md`](projects/README.md) yourself and open a pull request.

---

## What happens next

We read every project before adding it. We check that it is complete, safe to follow, and meets
the licence and photo points above. We may suggest changes. That's normal, and it isn't a
judgement on your project.

Once it's added:

- your project appears on [frindo.org](https://frindo.org/projects/), marked as a **community
  project, maintained by its author**
- questions about it go to you. People can open an issue and mention your GitHub name
- you can update it whenever you like, with another pull request

If a project stops working with Frindo and we can't reach its author, we may mark it as no longer
maintained, or take it down.

---

## Fixing the guides

Spotted a mistake, a broken link, or a step that confused you? Please tell us. Open an
[issue](https://github.com/frindo-robot/frindo/issues/new) saying which guide and which step, or
fix it yourself and open a pull request. The guides are the `.md` files in this repository, and the
pages on frindo.org are made from them.
