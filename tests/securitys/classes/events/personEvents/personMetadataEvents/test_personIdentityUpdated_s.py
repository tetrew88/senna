"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonIdentityUpdated
    target = PersonTarget()
