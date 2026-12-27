"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaHostSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaHostSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaHostSourceNameUpdated
    target = SennaHostTarget()
