"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostIdentityUpdated
    target = SennaHostTarget()
