"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonCreated
    target = PersonTarget()
