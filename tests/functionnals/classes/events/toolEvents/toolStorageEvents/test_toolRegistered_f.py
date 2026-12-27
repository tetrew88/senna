"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolRegistered
    target = ToolTarget()
