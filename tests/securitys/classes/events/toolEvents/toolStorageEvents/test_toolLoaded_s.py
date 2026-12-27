"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolLoaded
    target = ToolTarget()
