"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonExtraDataUpdated
    target = PersonTarget()
