"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessMetadataEvents.personAccessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessSourceNameUpdated
    target = PersonAccessTarget()
