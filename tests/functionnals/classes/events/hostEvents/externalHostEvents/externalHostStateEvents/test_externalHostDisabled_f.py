"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostDisabled
    target = ExternalHostTarget()
