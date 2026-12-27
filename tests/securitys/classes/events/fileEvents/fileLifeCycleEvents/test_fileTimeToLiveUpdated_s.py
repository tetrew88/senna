"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileTimeToLiveUpdated
    target = FileTarget()
