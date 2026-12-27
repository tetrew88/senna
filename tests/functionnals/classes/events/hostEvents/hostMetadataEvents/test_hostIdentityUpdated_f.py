"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostIdentityUpdated
    target = HostTarget()
