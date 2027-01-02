"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationMetadataEvents.personAuthorizationExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationExtraDataUpdated
    target = PersonAuthorizationTarget()
