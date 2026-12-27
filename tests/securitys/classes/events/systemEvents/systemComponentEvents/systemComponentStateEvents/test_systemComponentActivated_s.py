"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentActivated
    target = SystemComponentTarget()
