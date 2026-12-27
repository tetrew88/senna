"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostTagRemoved
    target = SennaHostTarget()
