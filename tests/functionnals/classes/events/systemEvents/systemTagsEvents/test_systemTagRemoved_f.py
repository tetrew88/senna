"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemTagRemoved
    target = SystemTarget()
