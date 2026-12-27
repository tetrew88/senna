"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentTagAdded
    target = SystemComponentTarget()
