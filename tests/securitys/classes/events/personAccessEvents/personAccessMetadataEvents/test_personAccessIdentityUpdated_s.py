"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessIdentityUpdated
    target = PersonAccessTarget()
