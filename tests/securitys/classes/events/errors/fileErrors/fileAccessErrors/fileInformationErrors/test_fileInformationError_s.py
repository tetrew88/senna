"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.fileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileInformationError
    target = FileTarget()
