"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostIdentityUpdated
    target = ExternalHostTarget()
