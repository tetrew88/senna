"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostActivated
    target = ExternalHostTarget()
