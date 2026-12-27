"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentUpdated
    target = SystemComponentTarget()
