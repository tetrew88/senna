"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_toolUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ToolUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ToolUnregistered
    target = ToolTarget()
