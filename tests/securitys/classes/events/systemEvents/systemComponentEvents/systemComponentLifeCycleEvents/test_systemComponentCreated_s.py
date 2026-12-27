"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentCreated
    target = SystemComponentTarget()
