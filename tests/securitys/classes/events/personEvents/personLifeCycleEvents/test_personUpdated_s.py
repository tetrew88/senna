"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonUpdated
    target = PersonTarget()
