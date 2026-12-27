"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileTimeToLiveResetted
    target = FileTarget()
