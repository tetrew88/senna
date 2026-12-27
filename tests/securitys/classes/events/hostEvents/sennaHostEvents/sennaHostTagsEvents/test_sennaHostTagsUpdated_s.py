"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostTagsUpdated
    target = SennaHostTarget()
