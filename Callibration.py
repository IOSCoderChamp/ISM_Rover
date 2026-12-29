from constants import REPO_PATH
import time
from git import Repo
from picamera2 import Picamera2

FOLDER_PATH = "/CallibrationImages"  

picam2 = Picamera2()

def git_push():
    try:
        repo = Repo(REPO_PATH)
        origin = repo.remote('origin')
        print('added remote')
        origin.pull()
        print('pulled changes')
        repo.git.add(REPO_PATH + FOLDER_PATH)
        repo.index.commit('New Photo')
        print('made the commit')
        origin.push()
        print('pushed changes')
    except:
        print('Couldn\'t upload to git')


def img_gen(name):
    t = time.strftime("_%H%M%S")
    imgname = (f'{REPO_PATH}/{FOLDER_PATH}/{name}{t}.jpg')
    return imgname


def take_photo():
    photos_taken = 0
    while True:
        picam2.start()
        success = picam2.autofocus_cycle() #Starts Autofocus
        if success:
            picam2.capture_file(img_gen("Callibrate"))
            photos_taken += 1
        else:
            raise Exception("AutoFocus Cycle did not work")
            picam2.stop()
        picam2.stop()
        if photos_taken >= 5:
            git_push()
            photos_taken = 0
        time.sleep(10)

def main():
    take_photo()


if __name__ == '__main__':
    main()