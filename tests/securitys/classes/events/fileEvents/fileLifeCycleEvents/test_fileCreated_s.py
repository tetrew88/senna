"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.fileLifeCycleEvents.fileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_fileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FileCreated
    target = FileTarget()
