"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.filePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_filePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FilePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FilePriorityError
    target = FileTarget()
