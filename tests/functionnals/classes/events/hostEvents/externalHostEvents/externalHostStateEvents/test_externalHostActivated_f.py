"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostActivated
    target = ExternalHostTarget()
