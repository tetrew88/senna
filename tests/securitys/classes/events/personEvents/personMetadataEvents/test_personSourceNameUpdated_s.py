"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonSourceNameUpdated
    target = PersonTarget()
