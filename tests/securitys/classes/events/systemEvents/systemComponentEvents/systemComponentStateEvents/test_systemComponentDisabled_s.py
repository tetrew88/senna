"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentDisabled
    target = SystemComponentTarget()
