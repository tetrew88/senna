"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemTagAdded
    target = SystemTarget()
