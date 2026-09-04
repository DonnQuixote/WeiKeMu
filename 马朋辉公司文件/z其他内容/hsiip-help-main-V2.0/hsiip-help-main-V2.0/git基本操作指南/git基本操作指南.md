# 一、git基本操作命令

Git 是一个分布式版本控制系统，广泛用于代码管理和协作开发。以下是一些常见的 Git 客户端操作命令及其示例：

### 1. 初始化一个 Git 仓库
```bash
git init
```
在当前目录初始化一个新的 Git 仓库。

### 2. 克隆一个现有的仓库
```bash
git clone <repository_url>
```
例如：
```bash
git clone https://github.com/user/repo.git
```
克隆一个远程仓库到本地。

### 3. 查看当前仓库的状态
```bash
git status
```
显示工作目录和暂存区的状态。

### 4. 添加文件到暂存区
```bash
git add <file>
```
例如：
```bash
git add README.md
```
将 `README.md` 文件添加到暂存区。你也可以使用通配符添加多个文件：
```bash
git add .
```
添加当前目录下的所有文件。

### 5. 提交已暂存的文件
```bash
git commit -m "commit message"
```
例如：
```bash
git commit -m "Initial commit"
```
提交暂存区的文件，并附上提交信息。

### 6. 查看提交历史
```bash
git log
```
显示提交历史。可以加上选项 `--oneline` 使输出更加简洁：
```bash
git log --oneline
```

### 7. 推送提交到远程仓库
```bash
git push <remote> <branch>
```
例如：
```bash
git push origin master
```
将本地 `master` 分支的提交推送到名为 `origin` 的远程仓库。

### 8. 拉取远程仓库的更新
```bash
git pull <remote> <branch>
```
例如：
```bash
git pull origin master
```
从远程 `master` 分支拉取更新并合并到本地分支。

### 9. 创建新分支
```bash
git branch <branch_name>
```
例如：
```bash
git branch feature-branch
```
创建一个名为 `feature-branch` 的新分支。

### 10. 切换到其他分支
```bash
git checkout <branch_name>
```
例如：
```bash
git checkout feature-branch
```
切换到 `feature-branch` 分支。Git 2.23 及以上版本推荐使用 `git switch`：
```bash
git switch feature-branch
```

### 11. 合并分支
```bash
git merge <branch_name>
```
例如：
```bash
git merge feature-branch
```
将 `feature-branch` 分支合并到当前分支。

### 12. 删除分支
```bash
git branch -d <branch_name>
```
例如：
```bash
git branch -d feature-branch
```
删除 `feature-branch` 分支。如果分支尚未合并，可以使用 `-D` 强制删除：
```bash
git branch -D feature-branch
```

### 13. 查看远程仓库
```bash
git remote -v
```
显示所有远程仓库的详细信息。

### 14. 添加远程仓库
```bash
git remote add <name> <url>
```
例如：
```bash
git remote add origin https://github.com/user/repo.git
```
添加一个名为 `origin` 的远程仓库。

### 15. 删除远程仓库
```bash
git remote remove <name>
```
例如：
```bash
git remote remove origin
```
删除名为 `origin` 的远程仓库。

### 16. 查看文件的变更
```bash
git diff
```
显示工作目录中尚未暂存的改动。

### 17. 暂存文件的部分改动
```bash
git add -p <file>
```
例如：
```bash
git add -p README.md
```
交互式地选择暂存 `README.md` 文件中的部分改动。

### 18. 显示已暂存的改动
```bash
git diff --cached
```
显示已经添加到暂存区但还未提交的改动。

### 19. 创建标签
```bash
git tag <tag_name>
```
例如：
```bash
git tag v1.0.0
```
创建一个名为 `v1.0.0` 的标签。推送标签到远程仓库：
```bash
git push origin v1.0.0
```

### 20. 恢复文件
```bash
git checkout -- <file>
```
例如：
```bash
git checkout -- README.md
```
将 `README.md` 文件恢复到上次提交的状态。

这些命令涵盖了日常使用 Git 的大部分操作，可以根据需要组合使用这些命令来管理代码版本。

# 二、git冲突处理

在使用 Git 进行版本控制时，合并或拉取操作可能会导致冲突（即，当两个不同的分支都修改了同一个文件的同一部分时）。处理冲突是开发过程中常见的一部分，以下是处理冲突的一些步骤和示例：

### 1. 触发冲突的操作
冲突通常发生在以下操作中：
- 合并分支 (`git merge`)
- 拉取更新 (`git pull`)
- 变基操作 (`git rebase`)

例如：
```bash
git merge feature-branch
```

### 2. 发现冲突
Git 会在发生冲突时停止操作，并提示哪些文件存在冲突：
```bash
CONFLICT (content): Merge conflict in <file>
Automatic merge failed; fix conflicts and then commit the result.
```
此时，可以使用 `git status` 查看冲突的文件：
```bash
git status
```
输出示例：
```bash
On branch master
You have unmerged paths.
  (fix conflicts and run "git commit")

Unmerged paths:
  (use "git add <file>..." to mark resolution)

    both modified:   <file>
```

### 3. 解决冲突
打开有冲突的文件，会看到类似下面的标记：
```plaintext
<<<<<<< HEAD
你的修改内容
=======
其他分支的修改内容
>>>>>>> feature-branch
```
在这些标记之间的内容就是冲突的部分。你需要手动编辑这些文件，决定保留哪部分内容或者如何合并两部分内容。

### 4. 标记冲突已解决
解决冲突并保存文件后，需要将这些文件添加到暂存区，标记冲突已解决：
```bash
git add <file>
```
例如：
```bash
git add README.md
```

### 5. 提交合并结果
最后，提交合并的结果：
```bash
git commit
```
通常，Git 会自动生成一条合并消息，你也可以编辑这个消息。

### 6. 继续之前中断的操作（如果适用）
如果你在执行 `git rebase` 时遇到了冲突，解决完冲突后需要继续变基操作：
```bash
git rebase --continue
```
如果你想中止变基操作：
```bash
git rebase --abort
```

### 示例流程

假设你在合并 `feature-branch` 到 `master` 分支时遇到冲突，处理流程如下：

1. 切换到 `master` 分支并拉取最新的更新：
   ```bash
   git checkout master
   git pull origin master
   ```

2. 尝试合并 `feature-branch`：
   ```bash
   git merge feature-branch
   ```

3. 发现冲突，查看冲突文件：
   ```bash
   git status
   ```

4. 打开冲突文件，手动解决冲突后保存文件。

5. 标记冲突已解决：
   ```bash
   git add <file>
   ```

6. 提交合并结果：
   ```bash
   git commit
   ```

通过这些步骤，你可以有效地处理和解决 Git 合并冲突。注意，在团队协作中，解决冲突后最好通知相关人员，以确保所有人都了解最新的代码状态。