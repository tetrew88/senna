"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostDisabled
    target = ExternalHostTarget()
