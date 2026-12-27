"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostExtraDataUpdated
    target = SennaHostTarget()
