"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostIdentityUpdated
    target = HostTarget()
