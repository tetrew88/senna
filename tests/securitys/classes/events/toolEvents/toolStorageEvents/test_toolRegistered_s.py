"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolRegistered
    target = ToolTarget()
