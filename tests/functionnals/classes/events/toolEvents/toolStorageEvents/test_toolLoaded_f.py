"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolStorageEvents.toolLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_toolLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ToolLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ToolLoaded
    target = ToolTarget()
