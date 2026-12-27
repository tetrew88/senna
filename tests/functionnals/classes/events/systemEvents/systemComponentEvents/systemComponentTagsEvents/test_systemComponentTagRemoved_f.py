"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentTagRemoved
    target = SystemComponentTarget()
