"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonCreated
    target = PersonTarget()
