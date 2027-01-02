"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessExtraDataUpdated
    target = PersonAccessTarget()
