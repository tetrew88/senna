"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.filePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_filePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FilePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FilePriorityError
    target = FileTarget()
