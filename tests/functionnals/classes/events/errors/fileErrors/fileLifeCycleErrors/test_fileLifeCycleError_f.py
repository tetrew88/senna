"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileLifeCycleErrors.fileLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileLifeCycleError
    target = FileTarget()
