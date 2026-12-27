"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostSourceNameUpdated
    target = SennaHostTarget()
