"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostIdentityUpdated
    target = SennaHostTarget()
