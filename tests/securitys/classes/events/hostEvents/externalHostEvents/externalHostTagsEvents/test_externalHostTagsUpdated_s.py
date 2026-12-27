"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostTagsEvents.externalHostTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostTagsUpdated
    target = ExternalHostTarget()
