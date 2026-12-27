"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostTagRemoved
    target = ExternalHostTarget()
