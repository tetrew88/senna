"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentDisabled
    target = SystemComponentTarget()
