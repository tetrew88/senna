"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_fileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FileTimeToLiveUpdated
    target = FileTarget()
