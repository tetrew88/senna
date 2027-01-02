"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessIdentityUpdated
    target = PersonAccessTarget()
