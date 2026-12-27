"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentCloned
    target = SystemComponentTarget()
