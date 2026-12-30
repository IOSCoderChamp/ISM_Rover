import time
import cv2
from constants import REPO_PATH
from git import Repo, GitCommandError


FOLDER_PATH = "/CallibrationImages"  
NUM_PHOTOS = 1


camOne = cv2.VideoCapture(0)
camOne.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG')) #sets filetype
#sets resolution
camOne.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
camOne.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)


def git_push():
    try:
        repo = Repo(REPO_PATH)
        origin = repo.remote('origin')
        print('added remote')
        origin.pull('main')
        print('pulled changes')
        repo.git.add(REPO_PATH + FOLDER_PATH)
        repo.index.commit('New Photo')
        print('made the commit')
        origin.push().raiseIfError()
        print('pushed changes')
    except GitCommandError as e:
        print('Git command failed', e)
    except Exception as e:
        print('Python error', e)


def img_gen(name):
    t = time.strftime("_%H%M%S")
    imgname = (f'{REPO_PATH}/{FOLDER_PATH}/{name}{t}.jpg')
    return imgname


def take_photo():
    photos_taken = 0
    while photos_taken < NUM_PHOTOS:
        ret, frame = camOne.read()
        if ret:
            cv2.imwrite(img_gen("Callibrate"), frame)
            photos_taken += 1
        else:
            git_push()
            raise Exception("Photo capture failed")
            camOne.release()
        if photos_taken >= NUM_PHOTOS:
            git_push()
        time.sleep(10)
    camOne.release()

def main():
    time.sleep(2)
    take_photo()


if __name__ == '__main__':
    main()