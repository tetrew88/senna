"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personMetadataEvents.personIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonIdentityUpdated
    target = PersonTarget()
