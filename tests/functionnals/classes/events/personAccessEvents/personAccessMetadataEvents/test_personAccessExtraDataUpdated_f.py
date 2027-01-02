"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessExtraDataUpdated
    target = PersonAccessTarget()
