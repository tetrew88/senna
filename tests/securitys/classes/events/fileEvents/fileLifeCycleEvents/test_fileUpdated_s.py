"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileUpdated
    target = FileTarget()
