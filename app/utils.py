import os
import shutil
import git
import stat
import logging

# Set up basic logging for debugging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def clone_repository(repo_url: str, target_dir: str) -> bool:
    """
    Clones a public GitHub repository to a local directory.
    """
    try:
        # If the directory already exists, clear it out first
        if os.path.exists(target_dir):
            shutil.rmtree(target_dir)

        logger.info(f"Cloning {repo_url} into {target_dir}...")
        git.Repo.clone_from(repo_url, target_dir)
        logger.info(f"Cloned {repo_url} from {target_dir}...")
        return True
    except Exception as e:
        logger.error(f"Error during cloning: {e}")

        return False

def remove_readonly(func, path, exc_info):
    """Clear the readonly bit and reattempt removal."""
    os.chmod(path, stat.S_IWRITE)
    func(path)


def clean_up_dir(directory: str):
    """Safely removes a directory even if files are read-only."""
    if os.path.exists(directory):
        try:
            shutil.rmtree(directory, onerror=remove_readonly)
            logger.info(f"Cleaned up directory: {directory}")
        except Exception as e:
            logger.error(f"Failed to delete {directory}: {e}")


def get_file_extension_stats(directory: str):
    """
    Optional: Useful for the UI to show what kind of files were processed.
    """
    stats = {}
    for root, _, files in os.walk(directory):
        for file in files:
            ext = os.path.splitext(file)[1]
            stats[ext] = stats.get(ext, 0) + 1
    return stats

from pathlib import Path

def get_repo_name(repo_url: str):
    return Path(repo_url.rstrip("/")).stem