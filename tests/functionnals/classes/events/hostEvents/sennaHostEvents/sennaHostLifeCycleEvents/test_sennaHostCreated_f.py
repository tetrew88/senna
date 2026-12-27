"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaHostCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaHostCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaHostCreated
    target = SennaHostTarget()
