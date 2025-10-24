import os, shutil
import sys, getopt


def transfer_files(src, dst):
    dst_dir_set = {}
    src_dir_set = {}

    for path, subdir, files in os.walk(dst):
        for sub_dir_name in subdir:
            dst_dir_set[sub_dir_name] = path + '\\' + sub_dir_name

    for path, subdir, files in os.walk(src):
        for sub_dir_name in subdir:
            src_dir_set[sub_dir_name] = path + '\\' + sub_dir_name

    for src_dir in list(src_dir_set.keys()):
        if src_dir in list(dst_dir_set.keys()):
            for path, subdir, files in os.walk(src_dir_set[src_dir]):
                for file in files:
                    shutil.move(path + '\\' + file, dst_dir_set[src_dir])


if __name__ == '__main__':
    dst = None
    src = None

    argv = sys.argv[1:]
    opts, args = getopt.getopt(argv, 'd:s:', 
                               ['dst=', 'src='])

    for opt, arg in opts:
        if opt in ['-d', '--dst']:
            dst = arg
        elif opt in ['-s', '--src']:
            src = arg

    if dst == None or os.path.exists(dst):
        print(f'[-] Error: destination argument wasn\'t provided or directory doesn\'st exist')
        exit(0)
    if src == None or os.path.exists(src):
        print(f'[-] Error: source argument wasn\'t provided or directory doesn\'t exist')
        exit(0)

    transfer_files(src, dst)
