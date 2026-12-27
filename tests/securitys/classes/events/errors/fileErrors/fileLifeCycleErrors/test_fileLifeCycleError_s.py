"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.fileLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileLifeCycleError
    target = FileTarget()
