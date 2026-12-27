"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostLost import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostLost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostLost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostLost
    target = ExternalHostTarget()
